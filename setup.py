"""Bundle canonical installer inputs; never maintain a second runtime source tree."""
from pathlib import Path
import shutil
from setuptools import setup
from setuptools.command.build_py import build_py

ROOT = Path(__file__).parent


class BuildRuntime(build_py):
    def run(self):
        super().run()
        dest = Path(self.build_lib) / 'claude_foundry' / '_payload'
        if dest.exists():
            shutil.rmtree(dest)
        for folder in ('.agents/skills', '.claude/agents', '.claude/skills', '.claude/framework', 'templates'):
            for source in (ROOT / folder).rglob('*'):
                if source.is_file() and '__pycache__' not in source.parts and source.suffix != '.pyc':
                    target = dest / source.relative_to(ROOT)
                    target.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copyfile(source, target)
        for source in [ROOT / 'LICENSE.md', ROOT / 'VERSION', *(ROOT / 'scripts').glob('*.py')]:
            target = dest / source.relative_to(ROOT)
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, target)


setup(cmdclass={'build_py': BuildRuntime})
