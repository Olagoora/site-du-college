
class CollegeDatabaseRouter:
    application_models = {
        "menu",
        "rubrique",
        "navigation",
        "sousnavigation",
        "content",
    }

    def db_for_read(self, model, **hints):
        if model._meta.app_label == "application":
            return "default"

        return "content"

    def db_for_write(self, model, **hints):
        return self.db_for_read(model, **hints)

    def allow_relation(self, obj1, obj2, **hints):
        return obj1._state.db == obj2._state.db

    def allow_migrate(self, db, app_label, model_name=None, **hints):
        if app_label == "application":
            return db == "default"

        return db == "content"