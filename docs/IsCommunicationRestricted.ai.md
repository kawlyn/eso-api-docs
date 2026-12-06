+++
title = "IsCommunicationRestricted"
api_version = "101051"
category = "General"
+++

# IsCommunicationRestricted

Checks if communication is restricted for the player.

## Signature

```lua
IsCommunicationRestricted()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isCommunicationRestricted | bool | Checks if communication is restricted. |

## Example

```lua
if IsCommunicationRestricted() then
    -- Handle restricted communication
end
