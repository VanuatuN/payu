"""Payu model interface for the SPEEDY atmosphere."""

import os

from payu.fsops import mkdir_p
from payu.models.model import Model


class Speedy(Model):
    def __init__(self, expt, name, config):
        super().__init__(expt, name, config)
        self.model_type = 'speedy'
        self.default_exec = 'speedy_coupled.exe'
        self.copy_inputs = False

    def setup(self):
        super().setup()
        if not os.path.isfile(os.path.join(self.work_path, 'fort.2')):
            raise FileNotFoundError(
                'SPEEDY input fort.2 not found in work directory; '
                'set atmosphere.input to a directory containing fort.*')
        mkdir_p(os.path.join(self.work_path, 'log'))

    def collate(self):
        pass