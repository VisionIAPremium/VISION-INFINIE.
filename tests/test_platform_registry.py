"""Tests for the VISION IA PREMIUM platform registry."""
import unittest

from core.platforms.registry import (
    GLOBAL_AI_CORE_SERVICES,
    PlatformStatus,
    get_platform,
    list_platforms,
    validate_registry,
)


class PlatformRegistryTests(unittest.TestCase):
    def test_eight_platforms_are_registered(self):
        self.assertEqual(len(list_platforms()), 8)

    def test_platform_keys_are_unique(self):
        keys = [item.key for item in list_platforms()]
        self.assertEqual(len(keys), len(set(keys)))

    def test_each_platform_has_acceptance_gates(self):
        for item in list_platforms():
            with self.subTest(platform=item.key):
                self.assertTrue(item.acceptance_gates)
                self.assertTrue(item.core_capabilities)

    def test_global_core_services_are_declared(self):
        self.assertIn("identity_and_authentication", GLOBAL_AI_CORE_SERVICES)
        self.assertIn("authorization_and_policy", GLOBAL_AI_CORE_SERVICES)
        self.assertIn("event_and_audit_log", GLOBAL_AI_CORE_SERVICES)

    def test_lookup_is_case_insensitive(self):
        self.assertEqual(get_platform("OMNIX").key, "omnix")

    def test_unknown_platform_returns_none(self):
        self.assertIsNone(get_platform("not-a-platform"))

    def test_static_registry_does_not_claim_operational_status(self):
        self.assertTrue(all(
            item.status != PlatformStatus.OPERATIONAL for item in list_platforms()
        ))
        self.assertEqual(validate_registry(), ())


if __name__ == "__main__":
    unittest.main()
