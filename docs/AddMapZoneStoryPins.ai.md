+++
title = "AddMapZoneStoryPins"
api_version = "101051"
category = "General"
+++

# AddMapZoneStoryPins

Adds map pins for zone stories to the current map.

## Signature

```lua
AddMapZoneStoryPins()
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
function CMapHandlers:RefreshZoneStory()
    RemoveMapZoneStoryPins()
    AddMapZoneStoryPins()
end
