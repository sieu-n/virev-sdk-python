from __future__ import annotations

import json
import typing

import generate

import virev


def test_every_generated_type_names_only_defined_types():
    """A nullable enum must not generate Literal[..., null], a name Python does not define."""
    for name in virev._generated.__all__:
        value = getattr(virev._generated, name)
        if isinstance(value, type) and issubclass(value, virev.Model):
            typing.get_type_hints(value)


def test_a_method_takes_callback_authorization_only_where_the_api_lists_its_header():
    doc = json.loads(generate.SNAPSHOT.read_text())
    creator = doc["paths"]["/v2/instagram/creator"]["get"]
    doc["paths"] = {"/v2/instagram/creator": doc["paths"]["/v2/instagram/creator"]}
    assert "callback_authorization" in generate.generate(doc)
    del creator["x-headers"]
    without = generate.generate(doc)
    assert "callback_url" in without and "callback_authorization" not in without


def test_every_typed_field_reads_a_key_of_its_schema():
    doc = json.loads(generate.SNAPSHOT.read_text())
    for name, schema in doc["components"]["schemas"].items():
        cls = getattr(virev._generated, name, None)
        if isinstance(cls, type) and issubclass(cls, virev.Model):
            keys = {key for key, _, _ in cls._fields.values()}
            assert set(schema.get("properties", {})) <= keys, name
