+++
title = "GetChampionSkillPosition"
api_version = "101051"
category = "General"
+++

# GetChampionSkillPosition

Returns the normalized X and Y coordinates for a specific champion skill.

## Signature

```lua
GetChampionSkillPosition(*integer* _championSkillId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| championSkillId | integer | The ID of the champion skill. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| normalizedX | number | The normalized X coordinate. |
| normalizedY | number | The normalized Y coordinate. |

## Example

```lua
local skillId = 12345
local positionX, positionY = GetChampionSkillPosition(skillId)
