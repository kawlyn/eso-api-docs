+++
title = "IsGuildBankOpen"
api_version = "101051"
category = "Guilds"
+++

# IsGuildBankOpen

Checks whether the guild bank interface is currently open.

## Signature

```lua
IsGuildBankOpen()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isGuildBankOpen | bool | True if the guild bank is open, false otherwise. |

## Example

```lua
if IsGuildBankOpen() then
    d("The guild bank is currently open.")
end
