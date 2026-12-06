+++
title = "GetNumOwnedCrownCrateTypes"
api_version = "101051"
category = "General"
+++

# GetNumOwnedCrownCrateTypes

Returns the number of Crown Crate types owned by the player.

## Signature

```lua
GetNumOwnedCrownCrateTypes()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| | | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numCrownCrateTypes | integer | The number of Crown Crate types owned by the player. |

## Example

```lua
local numOwnedCrateTypes = GetNumOwnedCrownCrateTypes()
if numOwnedCrateTypes > 0 then
    -- Logic to handle owned crates
end
