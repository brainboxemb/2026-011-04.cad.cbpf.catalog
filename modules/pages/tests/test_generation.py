"""Independent expectations for generation markers and variant aggregation."""

import unittest

from cad_model_pages.verify import (
    PagesVerificationError,
    _generation_state,
    _owner_generation_state,
    _verify_generation_card,
)


class GenerationTests(unittest.TestCase):
    def test_generation_is_independent_of_verification_and_old_images(self):
        generated = {"native": {"sc": "model.sc", "png": "model.png"}}
        cases = [
            (generated, "passed"),
            ({"native": {}}, "unknown"),
            ({**generated, "review": {"build_status": "passed",
                                       "verification_status": "failed"}}, "passed"),
            ({**generated, "review": {"build_status": "failed",
                                       "preview": "stale"}}, "failed"),
            ({"native": {}, "review": {"build_status": "failed",
                                       "preview": "unavailable"}}, "failed"),
            ({**generated, "review": {"build_status": "not_run"}}, "unknown"),
        ]
        for row, expected in cases:
            with self.subTest(row=row):
                self.assertEqual(_generation_state(row), expected)

    def test_all_variants_contribute_to_owner_state(self):
        passed = {"native": {"sc": "model.sc"}}
        failed = {"review": {"build_status": "failed"}}
        for rows, expected in [
            ([passed, passed], "passed"),
            ([passed, failed], "failed"),
            ([failed, passed], "failed"),
            ([passed, {}], "unknown"),
            ([], "unknown"),
        ]:
            with self.subTest(rows=rows):
                self.assertEqual(_owner_generation_state(rows), expected)

    def test_rendered_card_checks_exact_marker(self):
        card = ('<a class=cad-model-card href=/dev/models/sample/ '
                'data-cad-generation=failed>Sample</a>')
        _verify_generation_card(card, "/models/sample/", "failed")
        family = card.replace("Sample</a>", 'Sample<span class="cad-status cad-card-family">Family</span></a>')
        _verify_generation_card(family, "/models/sample/", "failed")
        for bad in (card.replace("failed", "passed"),
                    card.replace("data-cad-generation=failed", ""),
                    card + '<b class=cad-card-state>built</b>'):
            with self.assertRaises(PagesVerificationError):
                _verify_generation_card(bad, "/models/sample/", "failed")
