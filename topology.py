#!/usr/bin/env python3

from mininet.topo import Topo
from mininet.net import Mininet
from mininet.node import RemoteController, OVSKernelSwitch
from mininet.log import setLogLevel, info
from mininet.cli import CLI

class DynamicBlockerTopo(Topo):
    def build(self):
        # Create a single switch
        s1 = self.addSwitch('s1', cls=OVSKernelSwitch, protocols='OpenFlow13')

        # Create three hosts
        h1 = self.addHost('h1', ip='10.0.0.1/24', mac='00:00:00:00:00:01')
        h2 = self.addHost('h2', ip='10.0.0.2/24', mac='00:00:00:00:00:02')
        h3 = self.addHost('h3', ip='10.0.0.3/24', mac='00:00:00:00:00:03')

        # Connect hosts to the switch
        self.addLink(h1, s1)
        self.addLink(h2, s1)
        self.addLink(h3, s1)

def run_topology():
    topo = DynamicBlockerTopo()
    
    # Use RemoteController (this will connect to our Ryu controller)
    net = Mininet(topo=topo, controller=RemoteController, switch=OVSKernelSwitch)
    
    info('*** Starting Network\n')
    net.start()
    
    info('*** Running CLI\n')
    CLI(net)
    
    info('*** Stopping Network\n')
    net.stop()

if __name__ == '__main__':
    # Set the log level to print useful info
    setLogLevel('info')
    run_topology()
