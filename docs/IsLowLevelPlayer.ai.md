+++
title = "IsLowLevelPlayer"
api_version = "101051"
category = "General"
+++

# IsLowLevelPlayer

Returns true if the player is considered a low-level player.

## Signature

```lua
IsLowLevelPlayer()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isLowLevelPlayer | bool | Returns true if the player is considered a low-level player. |

## Example

```lua
if IsLowLevelPlayer() then
    personalCampaignType = PROMOTIONAL_EVENTS_PERSONAL_CAMPAIGN_TYPE_LOW_LEVEL_PLAYER
end
