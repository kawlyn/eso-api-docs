+++
title = "GetChampionClusterRootOffset"
api_version = "101051"
category = "General"
+++

# GetChampionClusterRootOffset

Returns the normalized X and Y offsets for a champion skill cluster root based on the provided skill ID.

## Signature

```lua
GetChampionClusterRootOffset(*integer* _championSkillId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| championSkillId | integer | The ID of the champion skill. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| normalizedOffsetX | number | The normalized X offset. |
| normalizedOffsetY | number | The normalized Y offset. |

## Example

```lua
local offsetX, offsetY = GetChampionClusterRootOffset(championSkillId)
