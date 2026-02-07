from HiggsAnalysis.CombinedLimit.PhysicsModel import *
import ROOT

class VcbModel(PhysicsModel):
    def __init__(self):
        PhysicsModel.__init__(self)
        # r = 0.5 * |Vcb|^2 ~ 0.5 * (0.041)^2 = 0.0008405
        self.r_value = 0.00084

    def doParametersOfInterest(self):
        # POI: mu
        # Nuisance: lambda_cal ("unconstrained multiplicative factor")
        # setConstant: r
        self.modelBuilder.doVar("mu[1,0,2]")
        self.modelBuilder.doVar("lambda_cal[1,0.5,2.0]")
        self.modelBuilder.doVar(f"r[{self.r_value}]")
        self.modelBuilder.out.var("r").setConstant(True)
        self.modelBuilder.doSet("POI", "mu,lambda_cal")
        # Scaling Functions
        # signal: mu * lambda_cal
        # bkg_wqq: (1 - mu*r) / (1 - r)
        self.modelBuilder.factory_('prod::scale_sig_total(mu, lambda_cal)')
        self.modelBuilder.factory_('expr::scale_wqq("(1 - @0 * @1) / (1 - @1)", mu, r)')

    def getYieldScale(self, bin, process):
        # signal -> mu * lambda
        if self.DC.isSignal[process]:
            return "scale_sig_total"
        # insitu calibration part (bkg_topbc) -> lambda
        if process == "bkg_topbc":
            return "lambda_cal"
            
        # normal wqq vkg $N_b1$ (bkg_wqq) -> (1-mu*r)/(1-r)
        if process == "bkg_wqq":
            return "scale_wqq"

        #  bkg_other $N_b0$ -> 1
        return 1

vcbModel = VcbModel()
