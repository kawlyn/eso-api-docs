+++
title = "GetBounty"
api_version = "101051"
category = "General"
+++

# GetBounty

Retrieves the player's current bounty value.

## Signature

```lua
GetBounty()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| bounty | integer | The player's current bounty value. |

## Example

```lua
local bounty = GetBounty()
if bounty > 0 then
    print("You have a bounty of " .. bounty)
end
