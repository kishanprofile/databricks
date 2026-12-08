%sql
select * from samples.bakehouse.sales_customers

# COMMAND ----------

_sqldf.write.mode("overwrite").saveAsTable("workspace.default.sales_customers")
