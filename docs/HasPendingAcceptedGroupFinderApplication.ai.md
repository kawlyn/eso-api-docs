+++
title = "HasPendingAcceptedGroupFinderApplication"
api_version = "101051"
category = "Group & Instance"
+++

# HasPendingAcceptedGroupFinderApplication

Checks if the player has an accepted application pending in the Group Finder.

## Signature

```lua
HasPendingAcceptedGroupFinderApplication()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasPendingapplication | bool | True if the player has an accepted application pending, otherwise false. |

## Example

```lua
if HasPendingAcceptedGroupFinderApplication() then
    -- Block the action because an application is pending
    return false
end
