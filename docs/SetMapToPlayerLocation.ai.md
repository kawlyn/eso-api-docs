+++
title = "SetMapToPlayerLocation"
api_version = "101051"
category = "General"
+++

# SetMapToPlayerLocation

Sets the map view to the player's current location.

## Signature

```lua
SetMapToPlayerLocation()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| setMapResult | SetMapResultCode | The result of the map setting operation. |

## Example

```lua
if SetMapToPlayerLocation() == SET_MAP_RESULT_MAP_CHANGED then
    CALLBACK_MANAGER:FireCallbacks("OnWorldMapChanged")
end
