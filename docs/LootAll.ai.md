+++
title = "LootAll"
api_version = "101051"
category = "General"
+++

# LootAll

Loots all items in the current container, optionally ignoring stolen items.

## Signature

```lua
LootAll(*bool* _ignoreStolenItems_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| ignoreStolenItems | bool | Determines whether to loot stolen items. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
LootAll(true)
