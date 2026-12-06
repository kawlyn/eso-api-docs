+++
title = "RequestMarketAnnouncement"
api_version = "101051"
category = "General"
+++

# RequestMarketAnnouncement

Requests market announcements from the server, typically used when displaying the market announcement scene or when waiting for announcements in the UI system manager.

## Signature

```lua
RequestMarketAnnouncement()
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
SCENE_MANAGER:Show("marketAnnouncement")
RequestMarketAnnouncement()
