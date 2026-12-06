+++
title = "HasShownPromotionalEventPersonalCampaignAnnouncement"
api_version = "101051"
category = "General"
+++

# HasShownPromotionalEventPersonalCampaignAnnouncement

Checks whether the promotional event personal campaign announcement has been displayed to the player.

## Signature

```lua
HasShownPromotionalEventPersonalCampaignAnnouncement()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasShownAnnouncement | bool | True if the announcement has been shown, false otherwise. |

## Example

```lua
if HasShownPromotionalEventPersonalCampaignAnnouncement() then
    print("The announcement has already been shown.")
else
    print("The announcement has not been shown yet.")
end
