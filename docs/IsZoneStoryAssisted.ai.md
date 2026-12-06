+++
title = "IsZoneStoryAssisted"
api_version = "101051"
category = "General"
+++

# IsZoneStoryAssisted

Returns whether the player is currently being assisted by the zone story tracker.

## Signature

```lua
IsZoneStoryAssisted()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isAssisted | bool | Returns true if the zone story tracker is currently assisting the player, otherwise false. |

## Example

```lua
local isZoneStoryAssisted = IsZoneStoryAssisted()
if isZoneStoryAssisted then
    -- Logic to handle when the tracker is assisting
end
