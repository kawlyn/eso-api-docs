+++
title = "DidDeathCauseDurabilityDamage"
api_version = "101051"
category = "General"
+++

# DidDeathCauseDurabilityDamage

Checks if the player's death resulted in durability damage.

## Signature

```lua
DidDeathCauseDurabilityDamage()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| causedDurabilityDamage | bool | Returns true if the player's death caused durability damage. |

## Example

```lua
if DidDeathCauseDurabilityDamage() then
    print("Durability damage occurred.")
end
