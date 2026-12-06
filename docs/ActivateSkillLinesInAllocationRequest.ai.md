+++
title = "ActivateSkillLinesInAllocationRequest"
api_version = "101051"
category = "General"
+++

# ActivateSkillLinesInAllocationRequest

Activates the specified skill lines in the allocation request.

## Signature

```lua
ActivateSkillLinesInAllocationRequest(*integer* _skillLineIdsToDeactivate_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skillLineIdsToDeactivate | integer | The IDs of the skill lines to activate. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
ActivateSkillLinesInAllocationRequest(unpack({12345, 67890}))
