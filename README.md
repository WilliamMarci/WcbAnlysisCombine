# WcbAnlysisCombine

## Initial Setup

At first, you need to set up your CMSSW environment like following:

```bash
cmsrel CMSSW_14_1_0_pre4
cd CMSSW_14_1_0_pre4/src
cmsenv
git -c advice.detachedHead=false clone --depth 1 --branch v10.5.0 https://github.com/cms-analysis/HiggsAnalysis-CombinedLimit.git HiggsAnalysis/CombinedLimit
cd HiggsAnalysis/CombinedLimit
scramv1 b clean; scramv1 b -j$(nproc --ignore=2) # always make a clean build, with n - 2 cores on the system
cd ../../
git clone https://github.com/WilliamMarci/WcbAnlysisCombine.git
cd WcbAnlysisCombine
```

each time you want to use the combine framework, you need to set up the environment by:

```bash
cd CMSSW_14_1_0_pre4/src
cmsenv
```

## Usage

In principle, there are two main steps to perform the combine analysis:

- step 1: make_yields.py: this script is used to make the datacard and the root file for combine. 

```shell
./make_yields.py --dbc 0.7 --cv 0.7 --lumi 41.5 --chunksize 100000 --mc_path "path/to/mc/*.root" --data_path "path/to/data/*.root"```
```

- step 2: write datacard: this script is used to write the datacard for combine. 

```shell
./write_datacard.py "path/to/yields.json" --lumi_scale 41.5
```

`VcbModel.py` is the model for the Wcb analysis.


However, we add an automatic scan script `do_scan_lambda.py` to perform the scan of lambda_cal and get the best fit value and the confidence interval. ** I recommend to run this script derectly after 
You can run it like this:

```shell
./do_scan_lambda.py
```