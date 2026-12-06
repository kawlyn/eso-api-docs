+++
title = "GetChampionClusterBackgroundTexture"
api_version = "101051"
category = "General"
+++

# GetChampionClusterBackgroundTexture

Returns the name of the background texture for a specific champion cluster based on the root champion skill ID.

## Signature

```lua
GetChampionClusterBackgroundTexture(*integer* _rootChampionSkillId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rootChampionSkillId | integer | The ID of the root champion skill for the cluster. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| texture | textureName | The name of the background texture for the specified champion cluster. |

## Example

```lua
local texture = GetChampionClusterBackgroundTexture(skillId)
