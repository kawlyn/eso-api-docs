+++
title = "IsItemLinkFromCrownCrate"
api_version = "101051"
category = "General"
+++

# IsItemLinkFromCrownCrate

Checks if the provided item link originates from a Crown Crate.

## Signature

```lua
IsItemLinkFromCrownCrate(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isFromCrownCrate | bool | True if the item link is from a Crown Crate, otherwise false. |

## Example

```lua
local isCrownCrateItem = IsItemLinkFromCrownCrate(itemLink)
