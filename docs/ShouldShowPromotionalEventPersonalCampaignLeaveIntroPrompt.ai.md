+++
title = "ShouldShowPromotionalEventPersonalCampaignLeaveIntroPrompt"
api_version = "101051"
category = "General"
+++

# ShouldShowPromotionalEventPersonalCampaignLeaveIntroPrompt

Determines whether to display the promotional event personal campaign leave intro prompt.

## Signature

```lua
ShouldShowPromotionalEventPersonalCampaignLeaveIntroPrompt()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| shouldShow | bool | True if the prompt should be shown, otherwise false. |

## Example

```lua
if ShouldShowPromotionalEventPersonalCampaignLeaveIntroPrompt() then
    ZO_Dialogs_ShowPlatformDialog("CONFIRM_LEAVE_PERSONAL_CAMPAIGN_INTRO")
end
