+++
title = "HasUnreceivedMail"
api_version = "101051"
category = "General"
+++

# HasUnreceivedMail

Checks whether the player has undelivered mail.

## Signature

```lua
HasUnreceivedMail()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| unreceived | bool | `true` if the player has undelivered mail, otherwise `false`. |

## Example

```lua
if HasUnreceivedMail() then
    print("You have undelivered mail.")
end
