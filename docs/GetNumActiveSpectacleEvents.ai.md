+++
title = "GetNumActiveSpectacleEvents"
api_version = "101051"
category = "General"
+++

# GetNumActiveSpectacleEvents

Returns the number of currently active spectacle events.

## Signature

```lua
GetNumActiveSpectacleEvents()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numActiveSpectacleEvents | integer | The number of currently active spectacle events. |

## Example

```lua
if GetNumActiveSpectacleEvents() > 0 then
    print("There are active spectacle events.")
end
