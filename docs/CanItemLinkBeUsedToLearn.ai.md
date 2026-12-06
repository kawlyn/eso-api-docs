+++
title = "CanItemLinkBeUsedToLearn"
api_version = "101051"
category = "General"
+++

# CanItemLinkBeUsedToLearn

Checks if the provided item link can be used to learn a skill or trait.

## Signature

```lua
CanItemLinkBeUsedToLearn(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canBeUsedToLearn | bool | True if the item link can be used to learn, false otherwise. |

## Example

```lua
local canBeUsedToLearn = CanItemLinkBeUsedToLearn(itemLink)
if canBeUsedToLearn then
    -- Logic to handle learnable item
end
