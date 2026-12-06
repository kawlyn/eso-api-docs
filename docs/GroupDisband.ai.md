+++
title = "GroupDisband"
api_version = "101051"
category = "Group & Instance"
+++

# GroupDisband

Disbands the player's current group.

## Signature

```lua
GroupDisband()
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
local dialog = DialogSystem.RequestDialog("GroupDisbandDialog")
dialog.data.acceptCallback = function(dialog)
    GroupDisband()
end
