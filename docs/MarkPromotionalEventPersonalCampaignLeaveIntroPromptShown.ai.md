+++
title = "MarkPromotionalEventPersonalCampaignLeaveIntroPromptShown"
api_version = "101051"
category = "General"
+++

# MarkPromotionalEventPersonalCampaignLeaveIntroPromptShown

Marks that the promotional event personal campaign leave intro prompt has been shown.

## Signature

```lua
MarkPromotionalEventPersonalCampaignLeaveIntroPromptShown()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
function OnConfirm(dialog)
    MarkPromotionalEventPersonalCampaignLeaveIntroPromptShown()
    dialog.data.confirmCallback()
end
