+++
title = "AddActiveChangeToAllocationRequest"
api_version = "101051"
category = "General"
+++

# AddActiveChangeToAllocationRequest

Adds an active change to the skill point allocation request.

## Signature

```lua
AddActiveChangeToAllocationRequest(*integer* _skillLineId_, *integer* _progressionId_, *[MorphSlot|#MorphSlot]* _morphSlot_, *bool* _isPurchased_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skillLineId | integer | The ID of the skill line. |
| progressionId | integer | The ID of the skill progression. |
| morphSlot | [MorphSlot|#MorphSlot] | The morph slot. |
| isPurchased | bool | Whether the active change is purchased. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local skillLineId = 12345
AddActiveChangeToAllocationRequest(skillLineId, skillData:GetProgressionId(), self.skillProgressionKey, self:IsPurchased())
