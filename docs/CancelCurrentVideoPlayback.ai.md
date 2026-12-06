+++
title = "CancelCurrentVideoPlayback"
api_version = "101051"
category = "General"
+++

# CancelCurrentVideoPlayback

Cancels the currently playing video.

## Signature

```lua
CancelCurrentVideoPlayback()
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
function ZO_MovieBackgroundFragment:Hide()
    CancelCurrentVideoPlayback()
    self:OnHidden()
end
