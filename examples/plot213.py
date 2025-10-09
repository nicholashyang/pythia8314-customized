from matplotlib import pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
pp   = PdfPages('fig213.pdf')
tmp1 = plt.figure(1)
tmp1.set_size_inches(8.00,6.00)
plot = open('fig213-0.dat')
plot = [line.split() for line in plot]
valx = [float(x[0]) for x in plot]
valy = [float(x[1]) for x in plot]
plt.plot( valx, valy, '-', color='black', label=r"event generation")
plot = open('fig213-1.dat')
plot = [line.split() for line in plot]
valx = [float(x[0]) for x in plot]
valy = [float(x[1]) for x in plot]
plt.plot( valx, valy, '-', color='red', label=r"SlowJet native")
plot = open('fig213-2.dat')
plot = [line.split() for line in plot]
valx = [float(x[0]) for x in plot]
valy = [float(x[1]) for x in plot]
plt.plot( valx, valy, '--', color='green', label=r"fjCore (via SlowJet)")
plot = open('fig213-3.dat')
plot = [line.split() for line in plot]
valx = [float(x[0]) for x in plot]
valy = [float(x[1]) for x in plot]
plt.plot( valx, valy, '-', color='blue', label=r"FastJet native")
plt.xlim( 0.000e+00, 1.000e+03)
plt.ylim( 5.000e-02, 1.000e+02)
plt.yscale('symlog', linthresh=2.50e-02)
plt.legend(frameon=False,loc='best')
plt.title(r"Time usage for jet finding")
plt.xlabel(r"$n_{\mathrm{analyzed}}$")
plt.ylabel(r"$\langle t \rangle$ (ms)")
pp.savefig(tmp1,bbox_inches='tight')
plt.clf()
pp.close()
