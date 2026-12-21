from setuptools import Distribution, setup
from setuptools.command.bdist_wheel import bdist_wheel as _bdist_wheel
from setuptools.command.install import install as _install


class BinaryDistribution(Distribution):
    def has_ext_modules(self):
        # Force platlib wheel layout for bundled native runtime files.
        return True


class install(_install):
    def finalize_options(self):
        super().finalize_options()
        self.install_lib = self.install_platlib


class bdist_wheel(_bdist_wheel):
    def finalize_options(self):
        super().finalize_options()
        self.root_is_pure = False

    def get_tag(self):
        _python, _abi, plat = super().get_tag()
        return ("py3", "none", plat)


setup(
    distclass=BinaryDistribution,
    cmdclass={"bdist_wheel": bdist_wheel, "install": install},
)
