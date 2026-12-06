+++
title = "GetTributePlayerExperienceInCurrentCampaignRank"
api_version = "101051"
category = "General"
+++

# GetTributePlayerExperienceInCurrentCampaignRank

Returns the player's current experience and the total experience required to reach the next rank in the Tribute system for a specific campaign.

## Signature

```lua
GetTributePlayerExperienceInCurrentCampaignRank(*id64:nilable* _campaignKey_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignKey | id64:nilable | The campaign key to query. If nil, uses the current campaign. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| experience | integer | The player's current experience points. |
| rankExperienceRequirement | integer | The total experience required to reach the next rank. |

## Example

```lua
local currentXPForRank = GetTributePlayerExperienceInCurrentCampaignRank(campaignKey)
