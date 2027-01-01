"""Static safety/contract checks for the SISCO AI HF prototype.

These checks do not claim that the model runs on a real ZeroGPU machine.
"""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


class PrototypeContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = (ROOT / "app.py").read_text(encoding="utf-8")
        cls.schema = (ROOT / "docs/hf-video-jobs-schema.sql").read_text(encoding="utf-8")
        cls.integration = (ROOT / "docs/hf-zerogpu-integration.md").read_text(encoding="utf-8")

    def test_prototype_uses_expected_model_and_zero_gpu_decorator(self):
        self.assertIn('Wan-AI/Wan2.1-T2V-1.3B-Diffusers', self.app)
        self.assertRegex(self.app, r"@spaces\.GPU\(duration=\d+\)")
        self.assertIn('api_name="generate_video"', self.app)

    def test_prototype_bounds_prompt_and_has_no_embedded_credentials(self):
        self.assertIn("prompt[:1500]", self.app)
        self.assertNotRegex(self.app, r"(?i)(hf_[A-Za-z0-9]{20,}|service_role.{0,20}eyJ)")

    def test_job_schema_is_private_and_owner_scoped(self):
        self.assertIn("user_id uuid not null references auth.users(id)", self.schema)
        self.assertIn("alter table public.video_generation_jobs enable row level security", self.schema.lower())
        self.assertRegex(self.schema.lower(), r"revoke all on table public\.video_generation_jobs from anon, authenticated")
        self.assertRegex(self.schema.lower(), r"grant all on table public\.video_generation_jobs to service_role")
        self.assertIn("completed_has_video", self.schema)

    def test_integration_plan_requires_owner_checks_and_private_storage(self):
        self.assertIn("verify ownership", self.integration)
        self.assertIn("private Supabase Storage bucket", self.integration)
        self.assertIn("No paid API, paid fallback", self.integration)

    def test_schema_is_documentation_not_an_applied_migration(self):
        self.assertIn("not an applied production migration", self.schema)


if __name__ == "__main__":
    unittest.main()
