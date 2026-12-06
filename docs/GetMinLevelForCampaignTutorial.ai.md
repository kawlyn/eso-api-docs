+++
title = "GetMinLevelForCampaignTutorial"
api_version = "101051"
category = "General"
+++

# GetMinLevelForCampaignTutorial

Returns the minimum player level required to access campaign tutorial content.

## Signature

```lua
GetMinLevelForCampaignTutorial()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| minLevelForCampaignTutorial | integer | The minimum player level required to access campaign tutorial content. |

## Example

```lua
local currentLevel = GetUnitLevel("player")
return currentLevel >= GetMinLevelForCampaignTutorial()
