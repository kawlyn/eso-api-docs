+++
title = "HasPlayerSeenTamrielTomesEndOfSeasonRecap"
api_version = "101051"
category = "General"
+++

# HasPlayerSeenTamrielTomesEndOfSeasonRecap

Returns a boolean indicating whether the player has viewed the End of Season recap.

## Signature

```lua
HasPlayerSeenTamrielTomesEndOfSeasonRecap()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| seen | bool | Indicates whether the player has viewed the End of Season recap. |

## Example

```lua
if HasPlayerSeenTamrielTomesEndOfSeasonRecap() then
    return false
end
