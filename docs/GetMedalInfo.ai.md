+++
title = "GetMedalInfo"
api_version = "101051"
category = "General"
+++

# GetMedalInfo

Retrieves information about a specific medal, including its name, icon, condition, and score reward.

## Signature

```lua
GetMedalInfo(medalId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| medalId | integer | The ID of the medal to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the medal. |
| iconTexture | textureName | The texture path for the medal icon. |
| condition | string | The condition string for the medal. |
| scoreReward | integer | The score value associated with the medal. |

## Example

```lua
local name, icon, _, scoreReward = GetMedalInfo(medalId)
self.nameLabel:SetText(zo_strformat(SI_BATTLEGROUND_MATCH_INFO_MEDAL_NAME_FORMATTER, name))
self.iconTexture:SetTexture(icon)
local points = count * scoreReward
