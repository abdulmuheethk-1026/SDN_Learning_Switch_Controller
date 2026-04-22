from ryu.base import app_manager
from ryu.controller import ofp_event
from ryu.controller.handler import CONFIG_DISPATCHER, MAIN_DISPATCHER
from ryu.controller.handler import set_ev_cls
from ryu.ofproto import ofproto_v1_3
from ryu.lib.packet import packet, ethernet, ipv4

import logging

class LearningSwitch(app_manager.RyuApp):
    OFP_VERSIONS = [ofproto_v1_3.OFP_VERSION]

    def __init__(self, *args, **kwargs):
        super(LearningSwitch, self).__init__(*args, **kwargs)
        self.mac_to_port = {}

        # 🔷 Logging setup
        handler = logging.FileHandler('sdn_log.txt')
        handler.setLevel(logging.INFO)
        formatter = logging.Formatter('%(asctime)s - %(message)s')
        handler.setFormatter(formatter)
        self.logger.addHandler(handler)

        # 🔷 Optional: Block a MAC (change if needed)
        self.BLOCKED_MAC = "00:00:00:00:00:09"

    # 🔷 Default flow: send unknown packets to controller
    @set_ev_cls(ofp_event.EventOFPSwitchFeatures, CONFIG_DISPATCHER)
    def switch_features_handler(self, ev):
        datapath = ev.msg.datapath
        parser = datapath.ofproto_parser
        ofproto = datapath.ofproto

        match = parser.OFPMatch()
        actions = [parser.OFPActionOutput(ofproto.OFPP_CONTROLLER)]

        self.add_flow(datapath, 0, match, actions)
        self.logger.info("Default flow installed (table-miss → controller)")

    # 🔷 Add flow helper
    def add_flow(self, datapath, priority, match, actions):
        parser = datapath.ofproto_parser
        ofproto = datapath.ofproto

        inst = [parser.OFPInstructionActions(
            ofproto.OFPIT_APPLY_ACTIONS, actions)]

        mod = parser.OFPFlowMod(
            datapath=datapath,
            priority=priority,
            match=match,
            instructions=inst
        )

        datapath.send_msg(mod)

    # 🔷 Packet handler
    @set_ev_cls(ofp_event.EventOFPPacketIn, MAIN_DISPATCHER)
    def packet_in_handler(self, ev):

        msg = ev.msg
        datapath = msg.datapath
        parser = datapath.ofproto_parser
        ofproto = datapath.ofproto

        dpid = datapath.id
        self.mac_to_port.setdefault(dpid, {})

        pkt = packet.Packet(msg.data)
        eth = pkt.get_protocol(ethernet.ethernet)

        src = eth.src
        dst = eth.dst
        in_port = msg.match['in_port']

        # 🔷 Logging
        self.logger.info("Packet | SW:%s SRC:%s DST:%s IN_PORT:%s",
                         dpid, src, dst, in_port)

        # 🔷 MAC Learning
        self.mac_to_port[dpid][src] = in_port
        self.logger.info("MAC Learned: %s -> port %s (switch %s)",
                         src, in_port, dpid)

        # 🔷 BLOCKING (Optional Feature)
        if src == self.BLOCKED_MAC or dst == self.BLOCKED_MAC:
            self.logger.info("BLOCKED traffic for MAC: %s", src)

            match = parser.OFPMatch(
                eth_src=src,
                eth_dst=dst
            )

            self.add_flow(datapath, 3, match, [])  # DROP
            return

        # 🔷 Forwarding Decision
        if dst in self.mac_to_port[dpid]:
            out_port = self.mac_to_port[dpid][dst]
        else:
            out_port = ofproto.OFPP_FLOOD

        self.logger.info("Forwarding → %s via port %s", dst, out_port)

        actions = [parser.OFPActionOutput(out_port)]

        # 🔷 Extract IP packet
        ip = pkt.get_protocol(ipv4.ipv4)

        # 🔷 INSTALL FLOWS ONLY IF KNOWN DESTINATION
        if out_port != ofproto.OFPP_FLOOD:

            # ==========================================
            # 🔥 1. MAC-BASED FLOW (CORE REQUIREMENT)
            # ==========================================
            mac_match = parser.OFPMatch(
                in_port=in_port,
                eth_src=src,
                eth_dst=dst
            )

            self.add_flow(datapath, 1, mac_match, actions)

            self.logger.info("MAC Flow Installed → %s → %s via port %s",
                             src, dst, out_port)

            # ==========================================
            # 🔥 2. PROTOCOL-BASED FLOW (EXTRA FEATURE)
            # ==========================================
            if ip:
                proto_match = parser.OFPMatch(
                    in_port=in_port,
                    eth_type=0x0800,   # IPv4
                    ip_proto=1,        # ICMP
                    eth_src=src,
                    eth_dst=dst
                )

                self.add_flow(datapath, 2, proto_match, actions)

                self.logger.info("ICMP Flow Installed → %s → %s",
                                 src, dst)

        # 🔷 Send packet
        out = parser.OFPPacketOut(
            datapath=datapath,
            buffer_id=msg.buffer_id,
            in_port=in_port,
            actions=actions,
            data=msg.data
        )

        datapath.send_msg(out)
