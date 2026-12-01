GRAPH_TEMPLATE = {
    'concept_desc': {
        'slots': ['concept'],
        'question': '什么是%concept%?/如何理解%concept%?',
        'cypher': "MATCH (n:Concept) WHERE n.name='%concept%' RETURN n.介绍 AS RES",
        'answer': '【%concept%】的解释：%RES%',
    },
    'concept_indicators': {
        'slots': ['concept'],
        'question': '%concept%包含哪些指标?/%concept%有哪些衡量指标?',
        'cypher': "MATCH (n:Concept)-[:include]->(m:Indicator) WHERE n.name='%concept%' RETURN SUBSTRING(REDUCE(s = '', x IN COLLECT(m.name) | s + '、' + x), 1) AS RES",
        'answer': '【%concept%】相关的指标包括：%RES%',
    },
    'indicator_desc': {
        'slots': ['indicator'],
        'question': '什么是%indicator%?/如何理解%indicator%?',
        'cypher': "MATCH (n:Indicator) WHERE n.name='%indicator%' RETURN n.介绍 AS RES",
        'answer': '【%indicator%】的解释：%RES%',
    },
    'indicator_concepts': {
        'slots': ['indicator'],
        'question': '%indicator%属于哪些业务概念?',
        'cypher': "MATCH (n:Concept)-[:include]->(m:Indicator) WHERE m.name='%indicator%' RETURN SUBSTRING(REDUCE(s = '', x IN COLLECT(n.name) | s + '、' + x), 1) AS RES",
        'answer': '【%indicator%】属于以下业务概念：%RES%',
    },
    'related_concepts': {
        'slots': ['concept'],
        'question': '与%concept%相关的概念有哪些?/%concept%会影响哪些其他概念?',
        'cypher': "MATCH (n:Concept)-[:relate]->(m:Concept) WHERE n.name='%concept%' RETURN SUBSTRING(REDUCE(s = '', x IN COLLECT(m.name) | s + '、' + x), 1) AS RES",
        'answer': '与【%concept%】相关的概念包括：%RES%',
    },
    'concept_by_module': {
        'slots': ['knowledge_module'],
        'question': '%knowledge_module%包含哪些业务概念？',
        'cypher': "MATCH (n:Concept) WHERE n.知识模块='%knowledge_module%' RETURN SUBSTRING(REDUCE(s = '', x IN COLLECT(n.name) | s + '、' + x), 1) AS RES",
        'answer': '【%knowledge_module%】模块包含的概念：%RES%',
    },
    'concept_by_type': {
        'slots': ['business_type'],
        'question': '%business_type%包含哪些业务概念？',
        'cypher': "MATCH (n:Concept) WHERE n.类型='%business_type%' RETURN SUBSTRING(REDUCE(s = '', x IN COLLECT(n.name) | s + '、' + x), 1) AS RES",
        'answer': '【%business_type%】包含的概念：%RES%',
    },
    'indicators_by_module': {
        'slots': ['knowledge_module'],
        'question': '%knowledge_module%有哪些相关指标？',
        'cypher': "MATCH (n:Indicator) WHERE n.知识模块='%knowledge_module%' RETURN SUBSTRING(REDUCE(s = '', x IN COLLECT(n.name) | s + '、' + x), 1) AS RES",
        'answer': '【%knowledge_module%】模块相关的指标：%RES%',
    },
    
    # 'mutual_impact': {
    #     'slots': ['concept1', 'concept2'],
    #     'question': '%concept1%和%concept2%之间有什么关系？',
    #     'cypher': """
    #         MATCH path = (n:Concept)-[:relate*1..2]-(m:Concept) 
    #         WHERE n.name='%concept1%' AND m.name='%concept2%'
    #         RETURN REDUCE(s = '', x IN NODES(path) | s + '->' + x.name)[2..] AS RES
    #         LIMIT 1
    #     """,
    #     'answer': '【%concept1%】和【%concept2%】的关系路径：%RES%',

    #     },

    'mutual_impact': {
        'slots': ['concept'],  # 改为单一概念
        'question': '%concept%与其他概念的关系？',
        'cypher': """
            MATCH path = (n:Concept)-[:relate]->(m:Concept) 
            WHERE n.name='%concept%'
            RETURN COLLECT(m.name) AS RES
        """,
        'answer': '【%concept%】与以下概念相关：%RES%',
            },

}