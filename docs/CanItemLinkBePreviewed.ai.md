+++
title = "CanItemLinkBePreviewed"
api_version = "101051"
category = "General"
+++

# CanItemLinkBePreviewed

Checks whether the specified item link can be displayed in the item preview window.

## Signature

```lua
CanItemLinkBePreviewed(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canPreview | bool | True if the item can be previewed, false otherwise. |

## Example

```lua
if CanItemLinkBePreviewed(itemLink) then
    return true
end
