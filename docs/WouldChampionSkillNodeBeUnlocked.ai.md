+++
title = "WouldChampionSkillNodeBeUnlocked"
api_version = "101051"
category = "General"
+++

# WouldChampionSkillNodeBeUnlocked

Checks if a specific champion skill node would be unlocked given a specific number of pending points.

## Signature

```lua
WouldChampionSkillNodeBeUnlocked(championSkillId, pendingPoints)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| championSkillId | integer | The ID of the champion skill node. |
| pendingPoints | integer | The number of pending points to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| unlocked | bool | True if the node would be unlocked, false otherwise. |

## Example

```lua
local unlocked = WouldChampionSkillNodeBeUnlocked(championSkillId, pendingPoints)
