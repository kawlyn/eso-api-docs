+++
title = "IsBankOpen"
api_version = "101051"
category = "General"
+++

# IsBankOpen

Checks whether the player's bank interface is currently open.

## Signature

```lua
IsBankOpen()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isBankOpen | bool | True if the bank is open, false otherwise. |

## Example

```lua
if IsBankOpen() then
    print("Bank is open")
end
