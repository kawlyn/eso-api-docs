+++
title = "IsCreatingHeraldryForFirstTime"
api_version = "101051"
category = "General"
+++

# IsCreatingHeraldryForFirstTime

Returns true if the player is creating a guild heraldry for the first time.

## Signature

```lua
IsCreatingHeraldryForFirstTime()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| creatingForFirstTime | bool | Returns true if the player is creating a guild heraldry for the first time. |

## Example

```lua
if IsCreatingHeraldryForFirstTime() then
    return zo_strformat(SI_GUILD_HERALDRY_PURCHASE_HERALDRY, ZO_Currency_FormatKeyboard(CURT_MONEY, pendingCost, format))
else
    return zo_strformat(SI_GUILD_HERALDRY_APPLY_CHANGES, ZO_Currency_FormatKeyboard(CURT_MONEY, pendingCost, format))
end
