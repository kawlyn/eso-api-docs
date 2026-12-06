+++
title = "HasShownMarketAnnouncement"
api_version = "101051"
category = "General"
+++

# HasShownMarketAnnouncement

Checks whether the market announcement has been displayed during the current login session.

## Signature

```lua
HasShownMarketAnnouncement()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasShownAnnouncement | bool | True if the market announcement has been shown, false otherwise. |

## Example

```lua
local hasShownMarketAnnouncement = HasShownMarketAnnouncement()
if hasShownMarketAnnouncement or self.waitingForMarketAnnouncements then
    -- Suppress all announcements
end
