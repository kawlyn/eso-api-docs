+++
title = "GetIntroGameplayExperienceData"
api_version = "101051"
category = "General"
+++

# GetIntroGameplayExperienceData

Retrieves data for the promotional event personal campaign of the specified type.

## Signature

```lua
GetIntroGameplayExperienceData(*[PromotionalEventsPersonalCampaignType|#PromotionalEventsPersonalCampaignType]* _personalCampaignType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| personalCampaignType | PromotionalEventsPersonalCampaignType | The type of personal campaign to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignKey | id64:nilable | The key of the campaign. |
| componentType | PromotionalEventCampaignComponentType: nilable | The type of the campaign component. |
| index | luaindex: nilable | The index of the campaign component. |

## Example

```lua
local campaignKey, componentType, index = GetIntroGameplayExperienceData(PROMOTIONAL_EVENTS_PERSONAL_CAMPAIGN_TYPE_RETURNING_PLAYER)
