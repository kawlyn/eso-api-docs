+++
title = "IsInImperialCity"
api_version = "101051"
category = "General"
+++

# IsInImperialCity

Returns a boolean indicating whether the player is currently in the Imperial City.

## Signature

```lua
IsInImperialCity()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isInImperialCity | bool | Returns `true` if the player is in the Imperial City, otherwise `false`. |

## Example

```lua
if IsInImperialCity() then
    -- Logic specific to Imperial City
else
    -- Logic for other areas
end
