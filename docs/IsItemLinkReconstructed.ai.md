+++
title = "IsItemLinkReconstructed"
api_version = "101051"
category = "General"
+++

# IsItemLinkReconstructed

Checks if the specified item link is a reconstructed item set collection piece.

## Signature

```lua
IsItemLinkReconstructed(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isReconstructed | bool | True if the item link is a reconstructed item set collection piece, otherwise false. |

## Example

```lua
if IsItemLinkReconstructed(itemLink) then
    topSubsection:AddLine("Reconstructed")
end
