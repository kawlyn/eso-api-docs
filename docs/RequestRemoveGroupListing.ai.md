+++
title = "RequestRemoveGroupListing"
api_version = "101051"
category = "Group & Instance"
+++

# RequestRemoveGroupListing

Requests the removal of the player's group listing from the group finder.

## Signature

```lua
RequestRemoveGroupListing()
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
function ZO_RemoveGroupListingButton_OnClicked(control)
    RequestRemoveGroupListing()
end
