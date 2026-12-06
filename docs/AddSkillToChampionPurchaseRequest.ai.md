+++
title = "AddSkillToChampionPurchaseRequest"
api_version = "101051"
category = "General"
+++

# AddSkillToChampionPurchaseRequest

Adds a champion skill to the pending purchase request with a specified number of points.

## Signature

```lua
AddSkillToChampionPurchaseRequest(*integer* _championSkillId_, *integer* _newPendingPoints_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| championSkillId | integer | The ID of the champion skill. |
| newPendingPoints | integer | The number of pending points to add to the purchase request. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local skillId = 12345
local points = 1
AddSkillToChampionPurchaseRequest(skillId, points)
