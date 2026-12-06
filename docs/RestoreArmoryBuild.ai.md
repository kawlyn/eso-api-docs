+++
title = "RestoreArmoryBuild"
api_version = "101051"
category = "General"
+++

# RestoreArmoryBuild

Restores the armory build specified by the given build index.

## Signature

```lua
RestoreArmoryBuild(*luaindex* _buildIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| buildIndex | luaindex | The index of the armory build to restore. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
RestoreArmoryBuild(selectedBuildIndex)
