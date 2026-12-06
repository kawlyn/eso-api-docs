+++
title = "IsMapLocationVisible"
api_version = "101051"
category = "General"
+++

# IsMapLocationVisible

Checks whether a specific map location is currently visible.

## Signature

```lua
IsMapLocationVisible(*luaindex* _locationIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| locationIndex | luaindex | The index of the map location to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isVisible | bool | True if the map location is visible, false otherwise. |

## Example

```lua
if IsMapLocationVisible(locationIndex) then
    -- Logic to handle the visible location
end
