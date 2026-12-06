+++
title = "DoesTributeSkipPatronDrafting"
api_version = "101051"
category = "General"
+++

# DoesTributeSkipPatronDrafting

Checks whether patron drafting is skipped in the Tribute system.

## Signature

```lua
DoesTributeSkipPatronDrafting()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| skipsDrafting | bool | Returns `true` if patron drafting is skipped, otherwise returns `false`. |

## Example

```lua
if not DoesTributeSkipPatronDrafting() then
    print("Patron drafting is active.")
end
