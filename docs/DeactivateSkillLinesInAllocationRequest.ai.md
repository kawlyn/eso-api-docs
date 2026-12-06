+++
title = "DeactivateSkillLinesInAllocationRequest"
api_version = "101051"
category = "General"
+++

# DeactivateSkillLinesInAllocationRequest

Removes skill lines from the current allocation request.

## Signature

```lua
DeactivateSkillLinesInAllocationRequest(*integer* _skillLineIdsToDeactivate_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skillLineIdsToDeactivate | integer | The ID of the skill line to deactivate. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
DeactivateSkillLinesInAllocationRequest(12345)
