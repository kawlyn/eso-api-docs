+++
title = "ClearTrackedZoneStory"
api_version = "101051"
category = "General"
+++

# ClearTrackedZoneStory

Removes the currently tracked zone story.

## Signature

```lua
ClearTrackedZoneStory()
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
if self:IsTracking() then
    ClearTrackedZoneStory()
end
