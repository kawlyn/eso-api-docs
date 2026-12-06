+++
title = "TrackPromotionalEventActivity"
api_version = "101051"
category = "General"
+++

# TrackPromotionalEventActivity

Tracks a specific promotional event activity and updates the HUD tracker to reflect the assisted aspiration.

## Signature

```lua
TrackPromotionalEventActivity(*id64* _campaignKey_, *luaindex* _activityIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignKey | id64 | The campaign key for the promotional event. |
| activityIndex | luaindex | The index of the activity to track. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
TrackPromotionalEventActivity(self:GetCampaignKey(), self.activityIndex)
HUD_TRACKER_MANAGER:SetAssistedAspiration(ZO_HUD_TRACKER_ASPIRATION.PROMOTIONAL_EVENT)
