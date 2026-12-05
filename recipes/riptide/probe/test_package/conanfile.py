from conan import ConanFile


class RiptideProbeTestConan(ConanFile):
    def requirements(self):
        self.requires(self.tested_reference_str)

    def test(self):
        self.output.info("riptide probe package ok")
