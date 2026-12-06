+++
title = "AddPassiveChangeToAllocationRequest"
api_version = "101051"
category = "General"
+++

# AddPassiveChangeToAllocationRequest

Adds a passive ability change to the current skill point allocation request.

## Signature

```lua
AddPassiveChangeToAllocationRequest(*integer* _skillLineId_, *integer* _abilityId_, *bool* _isRemoval_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skillLineId | integer | The ID of the skill line. |
| abilityId | integer | The ID of the ability. |
| isRemoval | bool | True if removing a point, false if adding. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
AddPassiveChangeToAllocationRequest(12345, 67890, true)
