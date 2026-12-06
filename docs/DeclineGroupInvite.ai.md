+++
title = "DeclineGroupInvite"
api_version = "101051"
category = "Group & Instance"
+++

# DeclineGroupInvite

Declines a group invitation sent by another player.

## Signature

```lua
DeclineGroupInvite()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
function ZO_GroupInviteProvider:Decline(data, button, openedFromKeybind)
    DeclineGroupInvite()
end
