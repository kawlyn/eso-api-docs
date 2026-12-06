+++
title = "RemoveFriend"
api_version = "101051"
category = "General"
+++

# RemoveFriend

Removes a friend from the player's friend list using the specified display name.

## Signature

```lua
RemoveFriend(*string* _displayName_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| displayName | string | The display name of the friend to remove. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
RemoveFriend(dialog.data.displayName)
