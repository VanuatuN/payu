"""Functions to support Slurm scheduling.

:copyright: Copyright 2011 Marshall Ward, see AUTHORS for details.
:license: Apache License, Version 2.0, see LICENSE for details.
"""

# Standard library
import os
from pathlib import Path
import re
import sys
import shlex
import subprocess
from typing import Any, Dict, Optional
import warnings

import json
from tenacity import retry, stop_after_delay

import payu.envmod as envmod
from payu.fsops import check_exe_path
from payu.manifest import Manifest
from payu.schedulers.scheduler import Scheduler


class Slurm(Scheduler):
    # TODO: __init__
    name = "slurm"
    def submit(self, pbs_script, pbs_config, pbs_vars=None, python_exe=None):


        if python_exe is None:
            python_exe = sys.executable

        if pbs_vars is None:
            pbs_vars = {}

        payu_path = pbs_vars.get('PAYU_PATH', os.path.dirname(sys.argv[0]))
        pbs_script = check_exe_path(payu_path, pbs_script)
        
        pbs_flags = []
        # Retrieve project and append to flags
        #pbs_flags.append('-A {}'.format(pbs_config.get('account'))) 
        pbs_flags.append('--partition={}'.format(pbs_config.get('partition')))
        #pbs_flags.append('--mpi={}'.format(pbs_config.get('pmix'))) 
        # Retrieve walltime and ntasks and append to flags
        pbs_flags.append('--time={}'.format(pbs_config.get('walltime'))) 
        pbs_flags.append('--ntasks={}'.format(pbs_config.get('ncpus')))
        pbs_flags.append('--nodes={}'.format(pbs_config.get('nnodes')))
        #pbs_flags.append('--ntasks-per-node={}'.format(pbs_config.get('npernode')))
        
        #pbs_flags.append('--mem={}'.format(pbs_config.get('mem')))
        #pbs_flags.append('--gres=tmpfs:{}'.format(pbs_config.get('mem')))

        # # Flags which need to be addressed
        # pbs_flags.append('--qos=debug')
        # pbs_flags.append('--cluster=c4')

        # Construct job submission command
        cmd = 'sbatch {flags} --wrap="{python} {script}"'.format(
            flags=' '.join(pbs_flags),
            python=python_exe,
            script=pbs_script
        )

        return cmd

def get_manifest_paths():
    """
    Return a list of paths from manifest files to use to check for
    storage paths
    """
    tmpmanifest = Manifest(config={}, reproduce=False)
    tmpmanifest.load_manifests()

    return tmpmanifest.get_all_previous_fullpaths()