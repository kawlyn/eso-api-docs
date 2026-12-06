+++
title = "DoesItemLinkFinishQuest"
api_version = "101051"
category = "General"
+++

# DoesItemLinkFinishQuest

Checks if the provided item link is a quest completion item.

## Signature

```lua
DoesItemLinkFinishQuest(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| finishesQuest | bool | True if the item link finishes a quest, false otherwise. |

## Example

```lua
if DoesItemLinkFinishQuest(itemLink) then
    -- Handle quest completion item
end
