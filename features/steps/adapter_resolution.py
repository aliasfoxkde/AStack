from behave import given, then, when

from scripts.resolve_adapter import load_registry, resolve_adapters


@given("no adapters are enabled")
def no_adapters_are_enabled(context):
    context.enabled_adapters = []


@given('adapter "{adapter_id}" is enabled')
def adapter_is_enabled(context, adapter_id):
    context.enabled_adapters = [adapter_id]


@when('I resolve capability "{capability}"')
def resolve_capability(context, capability):
    context.selected_adapters = resolve_adapters(
        load_registry(), capability, context.enabled_adapters
    )


@then("the selected adapter list is empty")
def selected_list_is_empty(context):
    assert context.selected_adapters == []


@then('adapter "{adapter_id}" requires provenance review')
def adapter_requires_review(context, adapter_id):
    adapter = next(item for item in context.selected_adapters if item["id"] == adapter_id)
    assert adapter["review_required"]


@then('adapter "{adapter_id}" is not loadable')
def adapter_is_not_loadable(context, adapter_id):
    adapter = next(item for item in context.selected_adapters if item["id"] == adapter_id)
    assert not adapter["loadable"]
